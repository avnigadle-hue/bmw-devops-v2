pipeline {
    agent any

    stages {
        stage('Check Environment') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'git --version'
                        sh 'python3 --version'
                        sh 'docker --version'
                        sh 'docker compose version'
                    } else {
                        bat 'git --version'
                        bat 'python --version'
                        bat 'docker --version'
                        bat 'docker compose version'
                    }
                }
            }
        }
    }
}