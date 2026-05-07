from django.db import models
from django.utils.text import slugify


class Service(models.Model):
	class Status(models.TextChoices):
		ACTIVE = 'active', 'Active'
		INACTIVE = 'inactive', 'Inactive'

	title = models.CharField(max_length=120)
	slug = models.SlugField(max_length=140, unique=True)
	description = models.CharField(max_length=255)
	details = models.TextField()
	icon = models.CharField(max_length=80, blank=True)
	image_url = models.URLField(blank=True)
	category = models.CharField(max_length=60, db_index=True)
	price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
	status = models.CharField(
		max_length=10,
		choices=Status.choices,
		default=Status.ACTIVE,
		db_index=True,
	)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_at']

	def save(self, *args, **kwargs):
		if not self.slug:
			self.slug = slugify(self.title)
		super().save(*args, **kwargs)

	def __str__(self):
		return self.title
