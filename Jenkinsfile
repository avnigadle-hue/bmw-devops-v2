pipeline {
    agent any

    options {
        disableConcurrentBuilds()
    }

    stages {

        stage('Check Environment') {
            steps {
                sh 'python3 --version'
                sh 'docker info'
                sh 'docker compose version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/python -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker compose build web'
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'docker compose up -d --no-build'
            }
        }

        stage('Health Check') {
            steps {
                sh 'docker compose exec -T web python -c "import urllib.request; print(urllib.request.urlopen(\'http://localhost:5001/health\', timeout=10).read().decode())"'
            }
        }
    }

    post {
        success {
            echo 'BMW V2 deployment successful!'
        }

        failure {
            echo 'BMW V2 pipeline failed!'
        }
    }
}