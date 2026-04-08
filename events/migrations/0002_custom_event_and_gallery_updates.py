# Generated manually for CustomEvent and Gallery updates

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
from django.utils import timezone


class Migration(migrations.Migration):

    dependencies = [
        ('events', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='gallery',
            name='event',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='gallery_images', to='events.event'),
        ),
        migrations.AddField(
            model_name='gallery',
            name='uploaded_at',
            field=models.DateTimeField(default=timezone.now),
        ),
        migrations.AlterModelOptions(
            name='gallery',
            options={'ordering': ['-uploaded_at']},
        ),
        migrations.CreateModel(
            name='CustomEvent',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('description', models.TextField()),
                ('event_type', models.CharField(help_text='e.g., Wedding, Birthday, Corporate, etc.', max_length=100)),
                ('preferred_date', models.DateField()),
                ('alternative_dates', models.CharField(blank=True, help_text='Comma-separated alternative dates', max_length=200)),
                ('guest_count', models.PositiveIntegerField()),
                ('budget_range', models.CharField(help_text='e.g., $500-$1000, $1000-$5000, etc.', max_length=50)),
                ('location_preference', models.TextField(blank=True)),
                ('special_requirements', models.TextField(blank=True)),
                ('contact_number', models.CharField(max_length=15)),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('status', models.CharField(choices=[('pending', 'Pending Review'), ('approved', 'Approved'), ('rejected', 'Rejected'), ('modified', 'Modified - Needs User Confirmation')], default='pending', max_length=20)),
                ('admin_notes', models.TextField(blank=True, help_text='Admin recommendations or rejection reasons')),
                ('admin_response_at', models.DateTimeField(blank=True, null=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-submitted_at'],
            },
        ),
    ]