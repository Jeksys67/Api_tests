pipeline {
    agent {
        label 'docker-agent'
    }

    stages {
        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install --upgrade pip'
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Ruff') {
            steps {
                sh '.venv/bin/ruff check .'
            }
        }

        stage('Tests') {
            steps {
                sh '.venv/bin/pytest -v --alluredir=allure-results'
            }
        }
    }

    post {
        always {
            allure([
                includeProperties: false,
                jdk: '',
                results: [[path: 'allure-results']]
            ])
        }
    }
}