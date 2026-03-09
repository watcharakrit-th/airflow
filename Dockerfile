# Use the version you are currently running (e.g., 2.10.2)
FROM apache/airflow:3.1.7

# Switch to the airflow user to install packages
USER airflow

# Copy your requirements file into the image
COPY requirements.txt /requirements.txt

# Install the packages. 
# We use --no-cache-dir to keep the image size small.
RUN pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r /requirements.txt