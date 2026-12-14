from locust import HttpUser, task, between
class CatalogueUser(HttpUser):
    host = "http://127.0.0.1:5000"
    wait_time = between(0.2, 1)
    @task
    def catalogue(self):
        self.client.get("/api/products")
