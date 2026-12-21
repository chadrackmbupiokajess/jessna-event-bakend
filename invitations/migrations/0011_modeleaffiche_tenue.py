from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("invitations", "0010_expertise")]

    operations = [
        migrations.AddField(
            model_name="modeleaffiche",
            name="tenue",
            field=models.CharField(blank=True, default="", max_length=80, verbose_name="tenue conseillée (facultatif)"),
        ),
    ]
