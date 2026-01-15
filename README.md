# 📦 ORDERMANAGEMENT-API 
A simple Order Management REST API built using Django and Django REST Framework, implementing role-based access control, JWT authentication, and nested order creation.


## 🛠️ Setup Instructions


1. **Clone the Repository**
   
   ```bash
   git clone https://github.com/Alan6282/OrderManagement-API.git
   cd OrderManagement-API
   ```

2. **Create Virtual Environment**
   ```powershell
   # Windows PowerShell
   python -m venv env
   ```
   ```bash
   # macOS/Linux
   python3 -m venv env
   ```

3. **Activate Virtual Environment**
   ```powershell
   # Windows PowerShell
   .\env\Scripts\activate
   ```
   ```bash
   # macOS/Linux
   source env/bin/activate
   ```

4. **Install Dependencies**
   ```powershell
   # Windows PowerShell
   pip install -r requirements.txt
   ```
   ```bash
   # macOS/Linux
   pip install -r requirements.txt
   ```

5. **Make Migrations**
   ```powershell
   # Windows PowerShell
   python manage.py makemigrations
   python manage.py migrate
   ```
   ```bash
   # macOS/Linux
   python3 manage.py makemigrations
   python3 manage.py migrate
   ```


6. **Run Development Server**
   ```powershell
   # Windows PowerShell
   python manage.py runserver
   ```
   ```bash
   # macOS/Linux
   python3 manage.py runserver
   ```

7. **Create Superuser** (Optional)
   ```powershell
   # Windows PowerShell
   python manage.py createsuperuser
   ```
   ```bash
   # macOS/Linux
   python3 manage.py createsuperuser
   ```
   Follow the prompts to create an admin user.

The API will be available at `http://127.0.0.1:8000/`


## API Endpoints 

### 🔐 JWT Authentication

The API implements JWT (JSON Web Token) authentication using `djangorestframework-simplejwt` for secure user authentication:

- **Token Types**
  - **Access Token**: Short-lived token (60 minutes) for API access
  - **Refresh Token**: Long-lived token (7 days) for obtaining new access tokens & logout






###  👤 User APIs


### 1. ➕ Register User (Customer)

`POST /api/users/register/`

Request

```json
{
  "username": "john",
  "password": "password123",
  "confirm_password":"password123"
}
```

Response 

```json
{
    "id": 4,
    "username": "john",
    "refresh": "refresh_token",
    "access": "access_token"
}
```


### 🔐 Login User


Request 

`POST /api/users/login/`

```json
{
      "username": "john",
      "password": "password123"
}
```

Response 

```json
{
     "refresh": "refresh_token",
    "access": "access_token"
}
```

### 🔄 Refresh Token

`POST /api/users/token/refresh/`


request 

```json 
{
    "refresh": "refresh_token",
}

```

Response 

```json 
{
    "access": "new_access_token",
    "refresh": "new_refresh_token"
}

```

### 🚪 Logout User

`POST /api/users/logout/`

`Headers`

```http

Authorization: Bearer <access_token>

```


Request 

```json 
{
       "refresh":"refresh_token"
}

```

Reponse 


```json 
{
    "details": "Logout successful."
}

```

## 📦 Product APIs (Admin Only)


`Headers`

```http

Authorization: Bearer <access_token>

```


### ➕ Create Product

`POST /api/products/`

Request 

```json 
{
  "name": "Laptop",
  "price": "55000.00",
  "stock": 10
}
```

Response 

```json 
{
    "id": 6,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 10
}
```

### 📄 List Products(Public Endpoint)





`GET /api/products/`



Response 


```json 

 [
  {
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 10
  }
]

```


### ✏️ Update Product (Admin Only)


`Headers`

```http

Authorization: Bearer <access_token>

```


Request 

`Updated the stocks to 15`

```json 
{
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 15
}
```

Response 

```json 
{
    "id": 1,
    "name": "Laptop",
    "price": "55000.00",
    "stock": 15
}
```


## 🧾 Order APIs


## ➕ Create Order (Customer)



`POST /api/orders/`


Request

```json 
{
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 2,
      "quantity": 1
    }
  ]
}
```

Response 

```json 
{
    "id": 4,
    "user": 4,
    "customer_name": "john",
    "status": "PLACED",
    "items": [
        {
            "id": 6,
            "product": 1,
            "product_name": "KeyBoard",
            "quantity": 2,
            "price": "999.99",
            "subtotal": "1999.98"
        },
        {
            "id": 7,
            "product": 2,
            "product_name": "Organic Coffee Beans 1kg",
            "quantity": 1,
            "price": "18.99",
            "subtotal": "18.99"
        }
    ],
    "total_amount": 2018.97,
    "created_at": "2026-01-15T14:09:54.151420Z"
}
```

### 📄 List Orders

Customer (own orders)

`GET /api/orders/`


Response 

```json
[
    {
        "id": 4,
        "user": 4,
        "customer_name": "john",
        "status": "PLACED",
        "items": [
            {
                "id": 6,
                "product": 1,
                "product_name": "KeyBoard",
                "quantity": 2,
                "price": "999.99",
                "subtotal": "1999.98"
            },
            {
                "id": 7,
                "product": 2,
                "product_name": "Organic Coffee Beans 1kg",
                "quantity": 1,
                "price": "18.99",
                "subtotal": "18.99"
            }
        ],
        "total_amount": 2018.97,
        "created_at": "2026-01-15T14:09:54.151420Z"
    }
]
```



Admin (all orders)

`GET /api/orders/`


```json 
[
    {
        "id": 1,
        "user": 1,
        "customer_name": "Hari",
        "status": "SHIPPED",
        "items": [
            {
                "id": 1,
                "product": 2,
                "product_name": "Organic Coffee Beans 1kg",
                "quantity": 2,
                "price": "18.99",
                "subtotal": "37.98"
            },
            {
                "id": 2,
                "product": 3,
                "product_name": "Green Tea Box (50 bags)",
                "quantity": 1,
                "price": "12.99",
                "subtotal": "12.99"
            }
        ],
        "total_amount": 50.97,
        "created_at": "2026-01-15T11:35:56.454954Z"
    },
    {
        "id": 2,
        "user": 1,
        "customer_name": "Hari",
        "status": "placed",
        "items": [
            {
                "id": 3,
                "product": 2,
                "product_name": "Organic Coffee Beans 1kg",
                "quantity": 2,
                "price": "18.99",
                "subtotal": "37.98"
            },
            {
                "id": 4,
                "product": 3,
                "product_name": "Green Tea Box (50 bags)",
                "quantity": 1,
                "price": "12.99",
                "subtotal": "12.99"
            }
        ],
        "total_amount": 50.97,
        "created_at": "2026-01-15T11:39:52.600794Z"
    },
    {
        "id": 3,
        "user": 3,
        "customer_name": "Arun",
        "status": "placed",
        "items": [
            {
                "id": 5,
                "product": 1,
                "product_name": "KeyBoard",
                "quantity": 1,
                "price": "999.99",
                "subtotal": "999.99"
            }
        ],
        "total_amount": 999.99,
        "created_at": "2026-01-15T11:56:21.585685Z"
    },
    {
        "id": 4,
        "user": 4,
        "customer_name": "john",
        "status": "PLACED",
        "items": [
            {
                "id": 6,
                "product": 1,
                "product_name": "KeyBoard",
                "quantity": 2,
                "price": "999.99",
                "subtotal": "1999.98"
            },
            {
                "id": 7,
                "product": 2,
                "product_name": "Organic Coffee Beans 1kg",
                "quantity": 1,
                "price": "18.99",
                "subtotal": "18.99"
            }
        ],
        "total_amount": 2018.97,
        "created_at": "2026-01-15T14:09:54.151420Z"
    }
]
```


🔍 Retrieve Order Details


user-specific 

`GET /api/orders/{id}/`


Response 


```json 
{
    "id": 4,
    "user": 4,
    "customer_name": "john",
    "status": "PLACED",
    "items": [
        {
            "id": 6,
            "product": 1,
            "product_name": "KeyBoard",
            "quantity": 2,
            "price": "999.99",
            "subtotal": "1999.98"
        },
        {
            "id": 7,
            "product": 2,
            "product_name": "Organic Coffee Beans 1kg",
            "quantity": 1,
            "price": "18.99",
            "subtotal": "18.99"
        }
    ],
    "total_amount": 2018.97,
    "created_at": "2026-01-15T14:09:54.151420Z"
}
```


Admin-specific 

`GET /api/orders/{id}/`


Admin can access any order 


Response 

```json 
{
    "id": 4,
    "user": 4,
    "customer_name": "john",
    "status": "PLACED",
    "items": [
        {
            "id": 6,
            "product": 1,
            "product_name": "KeyBoard",
            "quantity": 2,
            "price": "999.99",
            "subtotal": "1999.98"
        },
        {
            "id": 7,
            "product": 2,
            "product_name": "Organic Coffee Beans 1kg",
            "quantity": 1,
            "price": "18.99",
            "subtotal": "18.99"
        }
    ],
    "total_amount": 2018.97,
    "created_at": "2026-01-15T14:09:54.151420Z"
}
```


✏️ Update Order Status (Admin Only)


`PATCH /api/orders/{id}/`


Request

```json 
{
 "status":"SHIPPED"
}

```


Response 

```json 
{
    "id": 4,
    "user": 4,
    "customer_name": "john",
    "status": "SHIPPED",
    "items": [
        {
            "id": 6,
            "product": 1,
            "product_name": "KeyBoard",
            "quantity": 2,
            "price": "999.99",
            "subtotal": "1999.98"
        },
        {
            "id": 7,
            "product": 2,
            "product_name": "Organic Coffee Beans 1kg",
            "quantity": 1,
            "price": "18.99",
            "subtotal": "18.99"
        }
    ],
    "total_amount": 2018.97,
    "created_at": "2026-01-15T14:09:54.151420Z"
}
```

❌ Delete Order


DELETE /api/orders/orders/{id}/


```json 

{
    "error": "Orders cannot be deleted. Use status update to cancel."
}

```


### Project Structure 


```
📂 OrderManagement-API
┣ 📂 apps
┃ ┣ 📂 orders
┃ ┃ ┣ 📜 models.py        # Order & OrderItem database models
┃ ┃ ┣ 📜 serializers.py   # Read/write serializers for orders & items
┃ ┃ ┣ 📜 views.py         # OrderViewSet (create, list, update orders)
┃ ┃ ┣ 📜 permissions.py   # Customer vs Admin access control
┃ ┃ ┣ 📜 urls.py          # Order API routes (router-based)
┃ ┣ 📂 products
┃ ┃ ┣ 📜 models.py        # Product model (price, stock)
┃ ┃ ┣ 📜 serializers.py   # Product serializers
┃ ┃ ┣ 📜 views.py         # ProductViewSet (admin-only CRUD)
┃ ┃ ┣ 📜 permissions.py   # Admin-only product permissions
┃ ┃ ┣ 📜 urls.py          # Product API routes
┃ ┗ 📂 users
┃   ┣ 📜 models.py        # Uses Django built-in User model
┃   ┣ 📜 serializers.py   # Registration & authentication serializers
┃   ┣ 📜 views.py         # Register, login, logout, token refresh
┃   ┣ 📜 urls.py          # User authentication endpoints
┣ 📂 config
┃ ┣ 📜 settings.py        # Global project & DRF configuration
┃ ┣ 📜 urls.py            # Root URL configuration
┃ ┣ 📜 asgi.py            
┃ ┗ 📜 wsgi.py            
┣ 📜 manage.py            
┣ 📜 README.md            # Project documentation
┣ 📜 requirements.txt     # Python dependencies
┗ 📜 db.sqlite3           

```

