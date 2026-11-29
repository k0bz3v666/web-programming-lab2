from django.db import migrations

INSERT = """
INSERT INTO exchange_exchangeprogram (university, languages, places, deadline, description) VALUES
('Uniwersytet Warszawski, Польща', 'польська, англійська', '5', '2026-11-15', 'Найбільший університет Польщі з сильними факультетами біології та хімії. Курси можна обирати польською або англійською мовою.'),
('KU Leuven (Бельгія)', 'English', '2 місця', '2026-12-01', 'Один з найстаріших університетів Європи, відомий дослідженнями в біомедицині та науках про довкілля.'),
('Vilnius University, Литва', 'англійська', 'до 4', '2026-10-20', 'Найстаріший університет Литви з англомовними курсами з біології, хімії та фізики.'),
('Uniwersytet Jagielloński, Польща', 'Польська, Англійська', '3', '2026-11-15', 'Найстаріший університет Польщі в Кракові з сучасним кампусом природничих наук.'),
('University of Tartu - Естонія', 'англійська, естонська', '2', '2027-01-10', 'Провідний університет Естонії, сильний у молекулярній біології, генетиці та екології.'),
('Masaryk University, Чехія', 'англійська', '1 місце', '2026-09-30', 'Університет у Брно з дослідницьким центром довкілля RECETOX та курсами англійською мовою.');
"""

DELETE = "DELETE FROM exchange_exchangeprogram;"


class Migration(migrations.Migration):

    dependencies = [
        ('exchange', '0001_initial'),
    ]

    operations = [
        migrations.RunSQL(INSERT, DELETE),
    ]
