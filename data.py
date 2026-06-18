BASE_URL = 'https://stellarburgers.education-services.ru/api'

ENDPOINTS = {
    'register': '/auth/register',
    'login': '/auth/login',
    'user': '/auth/user',
    'orders': '/orders',
    'ingredients': '/ingredients',
}

INGREDIENTS = {
    'bun': '61c0c5a71d1f82001bdaaa6d',
    'meat': '61c0c5a71d1f82001bdaaa6f',
    'sauce': '61c0c5a71d1f82001bdaaa72',
    'invalid': 'invalid_hash_123',
}

MESSAGES = {
    'user_already_exists': 'User already exists',
    'required_fields': 'Email, password and name are required fields',
    'incorrect_credentials': 'email or password are incorrect',
    'ingredients_required': 'Ingredient ids must be provided',
    'not_authorised': 'You should be authorised',
}
