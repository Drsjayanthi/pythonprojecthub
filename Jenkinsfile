
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code retrieved from GitHub'
            }
        }

        stage('Build') {
            steps {
                echo 'Executing Python application'
                bat 'python app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running Python test cases'
                bat 'python -m unittest -v'
            }
        }
    }
}
