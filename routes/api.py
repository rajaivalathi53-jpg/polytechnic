from flask import Blueprint, request, jsonify
from models import db
from models.contact import ContactMessage

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/contact', methods=['POST'])
def submit_contact():
    data = request.get_json() if request.is_json else request.form
    
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    subject = data.get('subject', '').strip()
    message = data.get('message', '').strip()

    if not name or not email or not subject or not message:
        return jsonify({'success': False, 'message': 'Please fill out all fields.'}), 400

    if '@' not in email or '.' not in email:
        return jsonify({'success': False, 'message': 'Please enter a valid email address.'}), 400

    new_msg = ContactMessage(
        name=name,
        email=email,
        subject=subject,
        message=message
    )
    db.session.add(new_msg)
    db.session.commit()

    return jsonify({
        'success': True,
        'message': 'Thank you! Your message has been sent successfully. I will get back to you shortly.'
    })
