from django_elasticsearch_dsl import Document, fields
from django_elasticsearch_dsl.registries import registry
from .models import Job

@registry.register_document
class JobDocument(Document):
    posted_by = fields.ObjectField(properties={
        'id': fields.IntegerField(),
        'username': fields.TextField(),
    })

    class Index:
        name = 'jobs'
        settings = {'number_of_shards': 1, 'number_of_replicas': 0}

    class Django:
        model = Job
        fields = [
            'id',
            'title',
            'description',
            'location',
            'salary',
            'created_at',
        ]
