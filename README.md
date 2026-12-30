# docker-assignment
# Love Calculator – Docker Assignment

## 1. Application Description

The Love Calculator is a simple web application built using Python and Flask. It allows users to enter two names and generates a random love compatibility score between 40% and 100%.

The application uses SQLite to store calculation records, including the names entered and their generated scores.

## 2. Technologies Used

- Python 3.11
- Flask 3.1.0
- SQLite
- Docker
- Docker Compose

## 3. Project Structure

```text
docker-assignment/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── README.md
├── data/
└── screenshots/
```

## 4. Building the Docker Image

To build the Docker image, run:

```bash
docker build -t love-calculator .
```

## 5. Running the Application

The application can be started using Docker Compose:

```bash
docker compose up -d --build
```

Open the application in your browser:

http://localhost:5001

To stop the application:

```bash
docker compose down
```

## 6. Docker Volumes and Persistent Storage

A named Docker volume called `love-data` is used to store the SQLite database.

The volume is mounted at `/app/data` inside the application container. This ensures that database records remain available when the container is restarted or recreated.

The database path is configured using the `DATABASE_PATH` environment variable.

## 7. Docker Networking

Docker Compose automatically creates a default bridge network named `docker-assignment_default`.

The application container is connected to this network. Docker Compose allows services to communicate using their service names.

This project uses SQLite within the Flask application, so a separate database container or database network connection is not required.

## 8. Docker Compose Configuration

The Compose configuration defines:

- **web:** The Flask application service.
- **Ports:** Maps host port 5001 to container port 5001.
- **Environment:** Configures the SQLite database path.
- **Volumes:** Mounts the persistent `love-data` volume.
- **Restart policy:** Restarts the application unless it is explicitly stopped.

## 9. Docker Hub Repository

The application image is published to a public Docker Hub repository.

Repository: [INSERT YOUR DOCKER HUB REPOSITORY LINK]

To pull the image:

```bash
docker pull YOUR_USERNAME/love-calculator:latest
```

## 10. What I Learned

Through this assignment, I learned how to:

1. Containerise a Python Flask application using Docker.
2. Build and manage Docker images and containers.
3. Use Docker volumes to persist application data.
4. Configure Docker networking.
5. Deploy an application using Docker Compose.
6. Publish a Docker image to Docker Hub.