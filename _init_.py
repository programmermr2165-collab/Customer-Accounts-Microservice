from flask import Flask
from flask_talisman import Talisman

app = Flask(__name__)

# Talisman security headers configuration
talisman = Talisman(
    app,
    content_security_policy={
        'default-src': "'self'",
        'object-src': "'none'",
    },
    force_https=False,  # set True in production
    force_https_permanent=False,
    frame_options='SAMEORIGIN',
    session_cookie_secure=False,
)

# This adds headers like:
# Strict-Transport-Security
# X-Frame-Options: SAMEORIGIN
# X-Content-Type-Options: nosniff
# X-XSS-Protection: 1; mode=block
# Content-Security-Policy

from service import routes
