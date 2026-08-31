pipeline {
    agent {
        label 'docker-agent'
    }

    stages {
        stage('Check repository') {
            steps {
                sh 'echo "=== WORKSPACE ==="'
                sh 'pwd'

                sh 'echo "=== FILES ==="'
                sh 'ls -la'

                sh 'echo "=== GIT ==="'
                sh 'git status'
            }
        }
    }
}