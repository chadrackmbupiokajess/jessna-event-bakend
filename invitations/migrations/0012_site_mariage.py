import invitations.models
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("invitations", "0011_modeleaffiche_tenue")]

    operations = [
        migrations.AddField("modeleaffiche", "image_accueil", models.ImageField(blank=True, upload_to=invitations.models.chemin_image_fond)),
        migrations.AddField("modeleaffiche", "adresse_salle", models.CharField(blank=True, default="", max_length=180, verbose_name="adresse de la salle")),
        migrations.AddField("modeleaffiche", "ville", models.CharField(blank=True, default="", max_length=80)),
        migrations.AddField("modeleaffiche", "maps_url", models.URLField(blank=True, default="", max_length=500, verbose_name="lien Google Maps")),
        migrations.AddField("modeleaffiche", "hashtag", models.CharField(blank=True, default="", max_length=80)),
        migrations.AddField("modeleaffiche", "date_mariage", models.DateField(blank=True, null=True)),
        migrations.AddField("modeleaffiche", "histoire", models.JSONField(blank=True, default=invitations.models.histoire_initiale)),
        migrations.AddField("modeleaffiche", "programme", models.JSONField(blank=True, default=invitations.models.programme_initial)),
        migrations.AddField("modeleaffiche", "tenue_couleurs", models.JSONField(blank=True, default=invitations.models.tenue_couleurs_initiales)),
    ]
