from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('events', '0004_customevent_final_payment_amount_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='Feedback',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('rating', models.PositiveSmallIntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')])),
                ('comments', models.TextField(help_text='Share your event experience with us')),
                ('submitted_at', models.DateTimeField(auto_now_add=True)),
                ('custom_event', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='feedback', to='events.customevent')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='auth.user')),
            ],
            options={
                'ordering': ['-submitted_at'],
            },
        ),
    ]
