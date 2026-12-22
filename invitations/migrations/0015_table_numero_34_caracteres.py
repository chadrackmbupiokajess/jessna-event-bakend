from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("invitations", "0014_modeleaffiche_latitude_longitude"),
    ]

    operations = [
        migrations.AlterField(
            model_name="table",
            name="numero",
            field=models.CharField(max_length=34, verbose_name="numéro"),
        ),
    ]
