prerequisites:
- Docker
- Docker Compose

routes:
- GET /messages: Retrieve all messages from the database.
- POST /messages: Add a new message to the database. Expects a JSON body with a list of message contents.

This project is a simple FastAPI application that interacts with a PostgreSQL database to store and retrieve messages. The application is containerized using Docker, and the database connection is managed through environment variables.

how to run:
1. Ensure you have Docker and Docker Compose installed on your machine.
2. Clone the repository and navigate to the project directory.
3. Create a .env file in the root of the project with the following content, replacing the values as needed:
   ```
   POSTGRES_URL=postgresql://username:password@db:5432/osint_db
   POSTGRES_USER=username
   POSTGRES_PASSWORD=password
   POSTGRES_DB=osint_db
   ```
4. Run the following command to start the application and the database:
   ```
    docker-compose up --build
    ```
5. The FastAPI application will be available at http://localhost:8000, and you can interact with the API endpoints to manage messages.

6. To stop the application, use:
   ```
   docker-compose down
   ```
   or press Ctrl+C in the terminal where the application is running.

7. To view the API documentation, navigate to http://localhost:8000/docs in your web browser.
