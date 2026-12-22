from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("invitations", "0015_table_numero_34_caracteres"),
    ]

    operations = [
        migrations.AlterField(
            model_name="modeleaffiche",
            name="tenue",
            field=models.CharField(blank=True, default="", max_length=500, verbose_name="tenue conseillée (facultatif)"),
        ),
    ]
