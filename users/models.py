from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Студент'),
        ('teacher', 'Викладач'),
    )
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    xp = models.IntegerField(default=0, verbose_name="Досвід (XP)")

    @property
    def current_level(self):
        if self.xp < 100:
            return "Новачок"
        elif self.xp < 300:
            return "Активний студент"
        else:
            return "Експерт"

    @property
    def xp_progress(self):
        if self.xp < 100:
            return int((self.xp / 100) * 100)
        elif self.xp < 300:
            return int(((self.xp - 100) / 200) * 100)
        else:
            return 100

    def __str__(self):
        return f"{self.username} ({self.get_role_display()}) - {self.xp} XP"