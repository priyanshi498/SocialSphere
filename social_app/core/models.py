from django.db import models

class UserProfile(models.Model):
    username = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.username


class Post(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    content = models.TextField()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.TextField()


class Like(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)


class Follow(models.Model):
    follower = models.ForeignKey(
        UserProfile, related_name="follower", on_delete=models.CASCADE
    )
    following = models.ForeignKey(
        UserProfile, related_name="following", on_delete=models.CASCADE
    )
