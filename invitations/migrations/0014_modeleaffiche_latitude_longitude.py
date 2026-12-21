from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("invitations", "0013_alter_modeleaffiche_image_accueil"),
    ]

    operations = [
        migrations.AddField(
            model_name="modeleaffiche",
            name="latitude",
            field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, verbose_name="latitude"),
        ),
        migrations.AddField(
            model_name="modeleaffiche",
            name="longitude",
            field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, verbose_name="longitude"),
        ),
    ]
