pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "mayankparad/cache-dedup-project"
        KUBE_DEPLOYMENT = "cache-dedup-deployment"
    }

    stages {

        stage('Build Docker Image') {
            steps {
                script {
                    sh "docker build -t $DOCKER_IMAGE:latest ."
                }
            }
        }

        stage('Login to DockerHub') {
            steps {
                script {
                    withCredentials([usernamePassword(
                        credentialsId: 'jenkins-token',
                        usernameVariable: 'USER',
                        passwordVariable: 'PASS'
                    )]) {
                        sh "echo $PASS | docker login -u $USER --password-stdin"
                    }
                }
            }
        }

        stage('Push Image') {
            steps {
                script {
                    sh "docker push $DOCKER_IMAGE:latest"
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                script {
                    sh "kubectl apply -f deployment.yaml || true"
                    sh "kubectl rollout restart deployment cache-dedup-deployment || true"
                }
            }
        }
    }
}