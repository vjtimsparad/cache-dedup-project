pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "mayankparad/cache-dedup-project:latest"
    }

    stages {

        stage('Clone Repository') {
            steps {
                git 'https://github.com/vjtimsparad/cache-dedup-project.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh "docker build -t $DOCKER_IMAGE:latest ."
            }
        }

        stage('Login to DockerHub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'mayankparad', passwordVariable: 'Vjti@1234')]) {
                    sh "echo $PASS | docker login -u $USER --password-stdin"
                }
            }
        }

        stage('Push Image') {
            steps {
                sh "docker push $DOCKER_IMAGE:latest"
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh "kubectl apply -f deployment.yaml"
            }
        }

        stage('Restart Deployment') {
            steps {
                sh "kubectl rollout restart deployment cache-dedup-deployment"
            }
        }
    }
}