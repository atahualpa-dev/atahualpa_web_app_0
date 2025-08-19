from .celery import app as celery_app
__all__ = ('celery_app',)
import api.settings as settings

import firebase_admin
from firebase_admin import credentials

cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS)
firebase_admin.initialize_app(cred, {
    'storageBucket': settings.FIREBASE_STORAGE_BUCKET
})