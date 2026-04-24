class Endpoints:
    BASE_URL = "https://stellarburgers.education-services.ru"
    CREATING_USER = f"{BASE_URL}/api/auth/register"
    LOGIN_USER = f"{BASE_URL}/api/auth/login"
    LOGOUT_USER = f"{BASE_URL}/api/auth/logout"
    TOKEN_USER = f"{BASE_URL}/api/auth/token"
    GET_INGREDIENTS = f"{BASE_URL}/api/ingredients"
    CREATE_ORDER = f"{BASE_URL}/api/orders"
    DELETE_USER = f"{BASE_URL}/auth/user"
class ResponseCode:
    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    INTERNAL_SERVER_ERROR = 500

class ResponseMessages:
    USER_CREATED_SUCCESS = "User created successfully"
    USER_ALREADY_EXISTS = "User already exists"
    MISSING_FIELDS = "Email, password and name are required fields"
    INVALID_CREDENTIALS = "email or password are incorrect"
    ORDER_MISSING_INGREDIENTS = "Ingredient ids must be provided"
    ORDER_INVALID_HASH = "Internal Server Error"
    ORDER_UNAUTHORIZED = "You should be authorised"