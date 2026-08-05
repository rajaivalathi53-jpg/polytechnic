import os
import uuid
from werkzeug.utils import secure_filename
from flask import current_app

ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'svg'}
ALLOWED_DOCUMENT_EXTENSIONS = {'pdf'}

def allowed_file(filename, allowed_extensions=ALLOWED_IMAGE_EXTENSIONS):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def save_uploaded_file(file_obj, subfolder='', allowed_extensions=ALLOWED_IMAGE_EXTENSIONS):
    if not file_obj or file_obj.filename == '':
        return None
    
    if allowed_file(file_obj.filename, allowed_extensions):
        filename = secure_filename(file_obj.filename)
        # Add timestamp/uuid prefix to prevent collisions
        ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'bin'
        unique_name = f"{uuid.uuid4().hex[:8]}_{filename}"
        
        target_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], subfolder)
        os.makedirs(target_dir, exist_ok=True)
        
        file_path = os.path.join(target_dir, unique_name)
        file_obj.save(file_path)
        
        # Return web accessible path
        rel_path = f"/static/uploads/{subfolder}/{unique_name}".replace('//', '/').replace('\\', '/')
        return rel_path
    return None
