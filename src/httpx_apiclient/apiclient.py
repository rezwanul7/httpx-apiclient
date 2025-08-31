import httpx

class HttpClient:
    def __init__(self, base_url: str, headers: dict | None = None, timeout: int = 10):
        self.base_url = base_url
        self.headers = headers or {}
        self.timeout = timeout
        self.client = httpx.Client(base_url=base_url, headers=self.headers, timeout=self.timeout)

    def get(self, endpoint: str, params: dict | None = None):
        response = self.client.get(endpoint, params=params)
        response.raise_for_status()
        return response.json()

    def post(self, endpoint: str, data: dict | None = None):
        response = self.client.post(endpoint, json=data)
        response.raise_for_status()
        return response.json()

    def patch(self, endpoint: str, data: dict | None = None):
        response = self.client.patch(endpoint, json=data)
        response.raise_for_status()
        return response.json()

    def delete(self, endpoint: str):
        response = self.client.delete(endpoint)
        response.raise_for_status()
        return response.json()


if __name__ == '__main__':
    client = HttpClient(base_url='https://jsonplaceholder.typicode.com')

    # Example GET request
    print(client.get('/posts', params={'userId': 1}))

    # Example POST request
    print(client.post('/posts', data={'title': 'foo', 'body': 'bar', 'userId': 1}))

    # Example PATCH request
    print(client.patch('/posts/1', data={'title': 'updated title'}))

    # Example DELETE request
    print(client.delete('/posts/1'))