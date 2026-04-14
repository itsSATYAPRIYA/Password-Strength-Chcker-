# Numeric sequences
NUMERIC_SEQUENCES = [
    "123", "1234", "12345", "123456",
    "000", "111", "222", "999",
    "123123", "121212"
]

# Alphabet sequences
ALPHABET_SEQUENCES = [
    "abc", "abcd", "abcdef",
    "xyz"
]

# Keyboard patterns
KEYBOARD_PATTERNS = [
    "qwerty", "qwerty123",
    "asdf", "asdfgh", "asdf123",
    "zxcv", "zxcvb",
    "1q2w3e", "1qaz2wsx",
    "qazwsx", "plmokn"
]

# Common weak words
COMMON_WORDS = [
    "password", "admin", "welcome", "login",
    "user", "guest", "test", "root",
    "pass", "default", "access"
]

# Common combinations
COMMON_COMBINATIONS = [
    "password123",
    "admin123",
    "welcome123",
    "qwerty123",
    "abc123",
    "india123"
]

# Names
COMMON_NAMES = [
    "rahul", "rohit", "amit", "priya",
    "neha", "ankit", "sunita"
]

# Places
COMMON_PLACES = [
    "india", "kolkata", "delhi", "mumbai"
]

# Years / dates
DATES = [
    "1990", "2000", "2001", "2020", "2024", "2025"
]

# All patterns combined
COMMON_PATTERNS = (
    NUMERIC_SEQUENCES +
    ALPHABET_SEQUENCES +
    KEYBOARD_PATTERNS +
    COMMON_WORDS +
    COMMON_COMBINATIONS +
    COMMON_NAMES +
    COMMON_PLACES +
    DATES
)