from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, BooleanField
from wtforms.validators import DataRequired

class LinkForm(FlaskForm):
    url = StringField("URL", validators=[DataRequired()])
    annotation = TextAreaField("Annotation")
    tags = StringField("Tags (comma-separated)")
    is_public = BooleanField("Make this link public")
    submit = SubmitField("Save Link")

class CommentForm(FlaskForm):
    text = TextAreaField("Add a comment", validators=[DataRequired()])
    submit = SubmitField("Post Comment")
