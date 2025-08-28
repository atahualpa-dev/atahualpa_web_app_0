import firebase_admin
from firebase_admin import credentials, storage
from django.conf import settings

def get_firebase_bucket():
    """Devuelve el bucket de Firebase, inicializando si es necesario."""
    if not firebase_admin._apps:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS)
        firebase_admin.initialize_app(cred, {
            'storageBucket': settings.FIREBASE_STORAGE_BUCKET
        })
    return storage.bucket()
