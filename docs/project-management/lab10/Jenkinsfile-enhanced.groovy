pipeline {
    agent any
    options {
        disableConcurrentBuilds()
        timeout(time: 45, unit: 'MINUTES')
    }
    environment {
        LAB = 'docs/project-management/lab10'
        COMPOSE_PROJECT_NAME = 'techstore-lab10'
        COMPOSE_FILE = 'docs/project-management/lab10/docker-compose.lab10.yml'
    }
    stages {
        stage('Модульдік тест') {
            steps {
                sh '''
                    set -eu
                    git archive --output=lab10-tests.tar HEAD tests
                    mkdir -p lab10-test-context
                    tar xf lab10-tests.tar -C lab10-test-context
                    docker build -t "lab10-tests:$BUILD_NUMBER" -f "$LAB/test.Dockerfile" lab10-test-context/tests
                '''
                sh 'docker run --rm "lab10-tests:$BUILD_NUMBER"'
            }
        }
        stage('Образдарды құрастыру') {
            steps {
                script {
                    env.RELEASE = sh(script: 'git rev-parse HEAD', returnStdout: true).trim()
                }
                sh '''
                    set -eu
                    for app in backend frontend; do
                        git archive --output="$app.tar" "HEAD:$app"
                        docker build -t "techstore-$app:lab10-$RELEASE" - < "$app.tar"
                        rm "$app.tar"
                    done
                '''
            }
        }
        stage('Тест ортасына орналастыру') {
            steps {
                withCredentials([string(credentialsId: 'lab10-database-url', variable: 'LAB10_DATABASE_URL'),
                                 string(credentialsId: 'lab10-signing-key', variable: 'LAB10_SECRET_KEY')]) {
                    sh 'sh "$LAB/deploy.sh"'
                }
            }
            post {
                always {
                    script {
                        if (fileExists('lab10-event-' + env.BUILD_NUMBER + '.json')) {
                            archiveArtifacts artifacts: 'lab10-event-' + env.BUILD_NUMBER + '.json', fingerprint: true
                        }
                    }
                }
            }
        }
    }
}
