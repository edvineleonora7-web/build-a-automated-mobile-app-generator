Python
import os
import json
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_restful import Api, Resource

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'crud.sqlite')
db = SQLAlchemy(app)
ma = Marshmallow(app)
api = Api(app)

class AppTemplate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True)
    description = db.Column(db.String(200))
    platform = db.Column(db.String(10))

class AppTemplateSchema(ma.Schema):
    class Meta:
        fields = ('id', 'name', 'description', 'platform')

app_template_schema = AppTemplateSchema()
app_templates_schema = AppTemplateSchema(many=True)

class AppGenerator(Resource):
    def get(self):
        app_templates = AppTemplate.query.all()
        return app_templates_schema.jsonify(app_templates)

    def post(self):
        data = request.get_json()
        new_app_template = AppTemplate(name=data['name'], description=data['description'], platform=data['platform'])
        db.session.add(new_app_template)
        db.session.commit()
        return app_template_schema.jsonify(new_app_template)

class AppBuilder(Resource):
    def post(self, app_template_id):
        app_template = AppTemplate.query.get(app_template_id)
        if app_template:
            # Generate mobile app code based on the app template
            app_code = generate_app_code(app_template)
            return jsonify({'app_code': app_code})
        return jsonify({'error': 'App template not found'}), 404

def generate_app_code(app_template):
    # TO DO: implement the logic to generate mobile app code based on the app template
    pass

api.add_resource(AppGenerator, '/app_templates')
api.add_resource(AppBuilder, '/app_templates/<int:app_template_id>/build')

if __name__ == '__main__':
    app.run(debug=True)