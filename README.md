# MRZ Detection API

This project provides a simple API for detecting and parsing Machine Readable Zones (MRZs) from images of passports and other identification documents.

## Features

-   **MRZ Detection:**  Detects and extracts MRZ data from uploaded images.
-   **MRZ Parsing:**  Parses the extracted MRZ data into a structured JSON format.
-   **API Endpoints:**  Provides a simple API for uploading images and receiving MRZ data.
-   **Dockerized:**  The application is fully containerized with Docker for easy deployment and scalability.

## API Documentation

### Upload Image

-   **Endpoint:**  `/upload`
-   **Method:**  `POST`
-   **Description:**  Uploads an image file for MRZ detection and parsing.
-   **Request:**
    -   **Content-Type:**  `multipart/form-data`
    -   **Body:**
        -   `image`: The image file to be processed.
-   **Success Response:**
    -   **Content-Type:**  `application/json`
    -   **Body:**  A JSON object containing the parsed MRZ data.
-   **Error Response:**
    -   **Content-Type:**  `application/json`
    -   **Body:**  A JSON object containing an error message.

## Getting Started

### Prerequisites

-   [Docker](https://www.docker.com/get-started)

### Building and Running the Application

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/mrz-detection.git
    ```

2.  **Build the Docker image:**

    ```bash
    docker build -t mrz-detection .
    ```

3.  **Run the Docker container:**

    ```bash
    docker run -p 3000:3000 mrz-detection
    ```

4.  **Access the API:**

    The API will be available at  `http://localhost:3000`.
