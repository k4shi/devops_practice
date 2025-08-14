from django.db.models import Model, DateTimeField, CharField, FileField, TextField

# Create your models here.

class News(Model):
    title = CharField(max_length=255)
    file = FileField(upload_to='uploads/')
    content = TextField()
    created_at = DateTimeField(auto_now_add=True)

    class Meta:
        app_label = "news"
        db_table = "news"
