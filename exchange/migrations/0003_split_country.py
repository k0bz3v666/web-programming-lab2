from django.db import migrations, models


def split_country(apps, schema_editor):
    ExchangeProgram = apps.get_model('exchange', 'ExchangeProgram')
    for program in ExchangeProgram.objects.all():
        text = program.university.strip()
        if text.endswith(')') and '(' in text:
            name, country = text[:-1].rsplit('(', 1)
        elif ' - ' in text:
            name, country = text.rsplit(' - ', 1)
        elif ',' in text:
            name, country = text.rsplit(',', 1)
        else:
            name, country = text, ''
        program.university = name.strip()
        program.country = country.strip()
        program.save()


def join_country(apps, schema_editor):
    ExchangeProgram = apps.get_model('exchange', 'ExchangeProgram')
    for program in ExchangeProgram.objects.all():
        if program.country:
            program.university = f'{program.university}, {program.country}'
            program.save()


class Migration(migrations.Migration):

    dependencies = [
        ('exchange', '0002_initial_data'),
    ]

    operations = [
        migrations.AddField(
            model_name='exchangeprogram',
            name='country',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.RunPython(split_country, join_country),
    ]
