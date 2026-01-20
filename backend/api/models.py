from django.db import models
import uuid

class Transaction(models.Model): #transaction herite de model
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False) #UUID c'est une série de caractères et ce champ n'est pas modifiable
    text = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True) #la date est ajoutée automatiquement

    class Meta: #retourne la liste
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.text} ({self.amount})"
    
    