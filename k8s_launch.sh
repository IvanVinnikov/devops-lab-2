#!/bin/bash

# Перелік наших маніфестів (02-medium-level не включаємо, бо це був проміжний тренувальний крок)
CONFIG_FILE="k8s/01-config.yaml"
DB_DEPLOY="k8s/03-db.yaml"
API_DEPLOY="k8s/04-api.yaml"
LOGGER_DEPLOY="k8s/05-logger.yaml"

declare -a arr=($CONFIG_FILE
                $DB_DEPLOY
                $API_DEPLOY
                $LOGGER_DEPLOY)

check_file_exists() {
    if [ ! -f $1 ]; then
        printf "File not found: %s\n" $1
        exit 1
    fi   
}

apply_services() {
    echo "=== Запуск інфраструктури Kubernetes ==="
    for i in "${arr[@]}"
    do 
        check_file_exists $i
        kubectl apply -f $i
    done
    echo "=== Усі сервіси створено. Перевірка статусу: ==="
    kubectl get pods
}

delete_services() {
    echo "=== Видалення інфраструктури Kubernetes ==="
    for i in "${arr[@]}"
    do 
        check_file_exists $i
        kubectl delete -f $i 
    done
}

parse_arguments() {
    case "$1" in
        -r | --run )
            apply_services
            ;;
        -d | --delete )
            delete_services
            ;;
        * )
            echo "Використання: $0 {-r | --run | -d | --delete}"
            exit 1
    esac
    shift
}

parse_arguments "$@"