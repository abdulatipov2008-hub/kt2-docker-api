FROM python:3.12-slim
WORKDIR /root/devops-kt1/app
COPY . .
RUN chmod +x check.sh
RUN ./check.sh
EXPOSE 3000
CMD ["python3", "api.py"]
