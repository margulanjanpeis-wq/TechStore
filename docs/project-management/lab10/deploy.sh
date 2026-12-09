#!/bin/sh
set -eu
# Дерекқор контейнерін және ағымдағы қолданба образдарын алдын ала тексеру.
project=$(docker inspect -f '{{index .Config.Labels "com.docker.compose.project"}}' techstore-db-lab10)
test "$project" = techstore-lab10
case "$LAB10_DATABASE_URL" in
    postgresql://*@database-lab10:5432/techstore_lab10_test) ;;
    *) echo "Lab10 дерекқорының мекенжайын тексеріңіз" >&2; exit 1 ;;
esac
test "$(docker inspect -f '{{.State.Health.Status}}' techstore-db-lab10)" = healthy
for app in backend frontend; do
    name="techstore-$app-lab10"
    test "$(docker inspect -f '{{index .Config.Labels "com.docker.compose.project"}}' "$name")" = "$project"
    previous=$(docker inspect -f '{{.Image}}' "$name")
    docker image tag "$previous" "techstore-$app:lab10-before-$BUILD_NUMBER"
done
sh "$LAB/smoke-tests.sh"
export BACKEND_IMAGE="techstore-backend:lab10-$RELEASE"
export FRONTEND_IMAGE="techstore-frontend:lab10-$RELEASE"
docker compose config --quiet
export COMMIT_TIME=$(git show -s --format=%cI HEAD)
event() {
    python3 "$LAB/dora-metrics.py" record "$1"
}
apply() {
    docker compose up -d --no-deps --no-build backend-lab10 frontend-lab10
}
event started
if apply && sh "$LAB/smoke-tests.sh"; then
    event success
else
    event failed
    export BACKEND_IMAGE="techstore-backend:lab10-before-$BUILD_NUMBER"
    export FRONTEND_IMAGE="techstore-frontend:lab10-before-$BUILD_NUMBER"
    if apply && sh "$LAB/smoke-tests.sh"; then
        event recovered
    fi
    exit 1
fi
