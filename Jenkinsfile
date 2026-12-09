
pipeline {
    agent {
    	label 'windows-agent'
   }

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
                bat '"C:\\Users\\ICFAI TECH\\anaconda3\\python.exe" app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running Python test cases'
                bat '"C:\\Users\\ICFAI TECH\\anaconda3\\python.exe" -m unittest -v'
            }
        }
    }
}
