pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                sh '''
                python3 -m venv .venv
                .venv/bin/pip install -r requirements.txt pytest
                .venv/bin/python -m pytest
                '''
            }
        }
        stage('Build') {
            steps {
                sh 'docker build --network=host -t devops-app .'
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                docker rm -f devops-app || true
                docker run -d --name devops-app -p 5000:5000 devops-app
                '''
            }
        }
    }
}
