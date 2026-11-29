import re

from django.db import migrations, models


def places_to_digits(apps, schema_editor):
    ExchangeProgram = apps.get_model('exchange', 'ExchangeProgram')
    for program in ExchangeProgram.objects.all():
        numbers = re.findall(r'\d+', program.places)
        program.places = numbers[0] if numbers else '0'
        program.save()


class Migration(migrations.Migration):

    dependencies = [
        ('exchange', '0003_split_country'),
    ]

    operations = [
        migrations.RunPython(places_to_digits, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='exchangeprogram',
            name='places',
            field=models.PositiveIntegerField(),
        ),
    ]
