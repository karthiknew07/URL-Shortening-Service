# 🔗 URL Shortener API

Sample solution for the [URL Shortening Service](https://roadmap.sh/projects/url-shortening-service) challenge from [roadmap.sh](https://roadmap.sh).

A simple **RESTful API** built with Flask that allows users to shorten URLs, retrieve original URLs, update or delete them, and view usage statistics.

---

## 📌 Features

- Create short URLs  
- Retrieve original URLs from short codes  
- Update existing short URLs  
- Delete short URLs  
- Get statistics (access count, created/updated timestamps)  
- Minimal redirect support  

---

## ⚙️ Installation

1. Clone this repository:
   ```sh
   git clone https://github.com/your-username/url-shortener.git
   cd url-shortener
   ```
2. Create and activate a virtual environment:
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate   # macOS/Linux
   .venv\Scripts\activate      # Windows
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
4. Run the app:
   ```sh
   python app.py
   ```
   App will run at:
👉 http://127.0.0.1:5000

<br>

## 🛠️ API Endpoints

1. Create Short URL
   ```sh
   POST /shorten
   ```
   Request:
   ```sh
   {
      "url": "https://www.example.com/some/long/url"
    }
   ```
   Response:
   ```sh
    {
    "id": "1",
    "url": "https://www.example.com/some/long/url",
    "shortCode": "abc123",
    "createdAt": "2025-08-26T15:36:04Z",
    "updatedAt": "2025-08-26T15:36:04Z"
    }
   ```
3. Retrieve Original URL
   ```sh
    GET /shorten/<shortCode>
   ```
   Response:
   ```sh
   {
   "id": "1",
   "url": "https://www.example.com/some/long/url",
   "shortCode": "abc123",
   "createdAt": "2025-08-26T15:36:04Z",
   "updatedAt": "2025-08-26T15:36:04Z"
   }
   ```
5. Update Short URL
   ```sh
   PUT /shorten/<shortCode>
   ```
   Request:
   ```
   {
   "url": "https://www.example.com/some/updated/url"
   }
   ```

   Response:
   ```
   {
   "id": "1",
   "url": "https://www.example.com/some/updated/url",
    "shortCode": "abc123",
   "createdAt": "2025-08-26T15:36:04Z",
   "updatedAt": "2025-08-26T16:00:00Z"
   }
   ```

7. Delete Short URL
   ```sh
   DELETE /shorten/<shortCode>
   ```
   Response:
   ```sh
   204 No Content
   ```

8. Get URL Statistics
    ```sh 
    GET /shorten/<shortCode>/stats
    ```
    Response:
    ```sh
    {
   "id": "1",
   "url": "https://www.example.com/some/long/url",
   "shortCode": "abc123",
   "createdAt": "2025-08-26T15:36:04Z",
   "updatedAt": "2025-08-26T15:36:04Z",
   "accessCount": 10
   }
    ```

# 🧪 Testing with curl

   Create:
   ```sh
   curl -X POST http://127.0.0.1:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
   ```
   Retrieve:
   ```sh
   curl -X GET http://127.0.0.1:5000/shorten/<shortCode>
   ```
   Update:
   ```
   curl -X PUT http://127.0.0.1:5000/shorten/<shortCode> \
  -H "Content-Type: application/json" \
  -d '{"url": "https://newexample.com"}'
   ```
   Delete:
   ```
   curl -X DELETE http://127.0.0.1:5000/shorten/<shortCode>
   ```
   Stats:
   ```
   curl -X GET http://127.0.0.1:5000/shorten/<shortCode>/stats
   ```
# 📄  License
MIT License – feel free to use and modify.

## 🙌 Contributing
Pull requests are welcome! If you find any issues, please open an issue or create a PR.

---



 



