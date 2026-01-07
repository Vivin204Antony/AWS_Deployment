# Flask Registration Application

A simple Flask web application created for a Cloud Laboratory practical examination. This app captures user registration details (Name, Email, Password) and displays them on a success page.

## Live Demo
> **[View Live Deployment Here](https://flask-registration-app-env.eba-uxtn2n6h.ap-south-1.elasticbeanstalk.com/)**


## Project Structure

- `application.py`: The main Flask application file containing routes and logic.
- `templates/`: Contains HTML files for the web pages.
    - `register.html`: The registration form.
    - `success.html`: The success display page.
- `requirements.txt`: List of Python dependencies.

## Local Installation & Running

To run this project on your local machine:

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone https://github.com/Vivin204Antony/AWS_Deployment.git
    cd flask-registration-app
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python -m venv venv
    ```

3.  **Activate the Virtual Environment**:
    - **Windows**:
        ```powershell
        .\venv\Scripts\Activate
        ```
    - **Mac/Linux**:
        ```bash
        source venv/bin/activate
        ```

4.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

5.  **Run the Application**:
    ```bash
    python application.py
    ```
    The app will start at `http://127.0.0.1:5000/`.

## AWS Deployment Guide

Follow these steps to deploy this application on an AWS EC2 instance.

### 1. Launch an EC2 Instance
- Go to the AWS Console -> EC2 -> **Launch Instance**.
- **Name**: Flask-App-Server
- **OS Image**: Ubuntu Server 24.04 LTS (HVM) or Amazon Linux 2023.
- **Instance Type**: t2.micro (Free tier eligible).
- **Key Pair**: Create a new key pair (e.g., `my-key.pem`) and download it. **Keep this safe!**
- **Network Settings**:
    - Allow SSH traffic from Anywhere (0.0.0.0/0) (or My IP for security).
    - Allow HTTP traffic from the internet.
    - **Important**: Edit security group rules to allow **Custom TCP** on port **8000** (or 5000) so we can access the app.

### 2. Connect to the Instance
Open your terminal (or Putty) and run:
```bash
# Set permission for key (Mac/Linux only)
chmod 400 my-key.pem

# SSH into the instance (replace generic-ip with your Instance Public IP)
ssh -i "my-key.pem" ubuntu@<YOUR_EC2_PUBLIC_IP>
```

### 3. Setup the Server
Update packages and install Python/Pip/Git:
```bash
sudo apt update
sudo apt install python3-pip python3-venv git -y
```

### 4. Clone and Install
Clone your repository onto the server:
```bash
git clone https://github.com/Vivin204Antony/AWS_Deployment.git
cd AWS_Deployment/flask-registration-app  # Adjust path if needed
```

Create environment and install requirements:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 5. Run the Application
Use `gunicorn` for a production-ready server (included in requirements.txt):

```bash
gunicorn -w 4 -b 0.0.0.0:8000 application:application
```
*   `-w 4`: Uses 4 worker processes.
*   `-b 0.0.0.0:8000`: Binds to all network interfaces on port 8000.

### 6. Verify Deployment
Open your web browser and visit:
`http://<YOUR_EC2_PUBLIC_IP>:8000`

You should see the registration form!
