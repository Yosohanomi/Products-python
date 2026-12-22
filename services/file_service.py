import os
import uuid

from flask import Flask, current_app
from werkzeug.utils import secure_filename

allowed_extensions = ['jpg', 'jpeg', 'png', 'webp']
MAX_SIZE = 5 * 1024 * 1024
def save_product_image(file):
    if not file or file.filename == '':
        raise ValueError('Please select an image')

    extension = file.filename.rsplit('.', 1)[-1].lower()

    if extension not in allowed_extensions:
        raise ValueError('Invalid file format')

    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)

    if file_size > MAX_SIZE:
        raise ValueError('Image size must not exceed 5MB')

    filename = secure_filename(file.filename)

    filename = f"{uuid.uuid4().hex}_{filename}"

    uploaded_folder = current_app.config.get('UPLOAD_FOLDER')

    os.makedirs(uploaded_folder, exist_ok=True)

    file.save(os.path.join(uploaded_folder, filename))

    return filename
