# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Bacsi(models.Model):
    mabs = models.TextField(primary_key=True)
    auth_id = models.UUIDField(unique=True, blank=True, null=True)
    hoten = models.TextField()
    gioitinh = models.TextField(blank=True, null=True)
    ngaysinh = models.DateField(blank=True, null=True)
    chuyenkhoa = models.TextField(blank=True, null=True)
    sdt = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'bacsi'


class Benhnhan(models.Model):
    mabn = models.CharField(primary_key=True, max_length=100)
    hotenbn = models.CharField(max_length=100)
    gioitinh = models.CharField(max_length=4, blank=True, null=True)
    ngaysinh = models.DateField(blank=True, null=True)
    sdt = models.CharField(max_length=100, blank=True, null=True)
    diachi = models.CharField(max_length=100, blank=True, null=True)
    cccd = models.CharField(max_length=12, blank=True, null=True)
    sobhyt = models.CharField(max_length=20, blank=True, null=True)
    maxa = models.CharField(max_length=50, blank=True, null=True)
    matinh = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'benhnhan'


class Chidinhkythuat(models.Model):
    macd = models.CharField(primary_key=True, max_length=15)
    mapk = models.ForeignKey('Phieukham', models.DO_NOTHING, db_column='mapk')
    mabs = models.ForeignKey(Bacsi, models.DO_NOTHING, db_column='mabs', blank=True, null=True)
    makt = models.ForeignKey('Danhmuckythuat', models.DO_NOTHING, db_column='makt', blank=True, null=True)
    ngaycd = models.DateTimeField(blank=True, null=True)
    trangthaithuchien = models.CharField(max_length=50, blank=True, null=True)
    ketqua = models.TextField(blank=True, null=True)
    ghichu = models.TextField(blank=True, null=True)
    magia = models.CharField(max_length=10, blank=True, null=True)
    chiphi = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'chidinhkythuat'


class CtDonthuoc(models.Model):
    pk = models.CompositePrimaryKey('madt', 'mathuoc')
    madt = models.ForeignKey('Donthuoc', models.DO_NOTHING, db_column='madt')
    mathuoc = models.ForeignKey('Danhmucthuoc', models.DO_NOTHING, db_column='mathuoc')
    soluong = models.IntegerField()
    lieudung = models.CharField(max_length=100, blank=True, null=True)
    songay = models.IntegerField(blank=True, null=True)
    thanhtien = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ct_donthuoc'


class Danhmuckythuat(models.Model):
    makt = models.CharField(primary_key=True)
    tenkt = models.CharField(max_length=255)
    sttchung = models.IntegerField(blank=True, null=True)
    tenchung = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'danhmuckythuat'


class Danhmucthuoc(models.Model):
    mathuoc = models.CharField(primary_key=True)
    loaithuoc = models.CharField(max_length=50, blank=True, null=True)
    tenthuoc = models.CharField(max_length=255)
    hoatchat = models.CharField(max_length=100, blank=True, null=True)
    donvitinh = models.CharField(max_length=50, blank=True, null=True)
    hamluong = models.CharField(max_length=100, blank=True, null=True)
    dangbaoche = models.CharField(max_length=100, blank=True, null=True)
    giaban = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    chedosudung = models.CharField(max_length=255, blank=True, null=True)
    chongchidinh = models.TextField(blank=True, null=True)
    lieudung = models.CharField(max_length=255, blank=True, null=True)
    ghichu = models.TextField(blank=True, null=True)
    nhasanxuat = models.CharField(max_length=100, blank=True, null=True)
    trangthai = models.BooleanField(blank=True, null=True)
    hansudung = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'danhmucthuoc'


class Dieuduong(models.Model):
    madd = models.TextField(primary_key=True)
    auth_id = models.UUIDField(unique=True, blank=True, null=True)
    hoten = models.TextField()
    gioitinh = models.TextField(blank=True, null=True)
    ngaysinh = models.DateField(blank=True, null=True)
    sdt = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dieuduong'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.SmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Donthuoc(models.Model):
    madt = models.CharField(primary_key=True)
    mapk = models.OneToOneField('Phieukham', models.DO_NOTHING, db_column='mapk')
    mabs = models.ForeignKey(Bacsi, models.DO_NOTHING, db_column='mabs')
    ngaylapdon = models.DateField(blank=True, null=True)
    ghichu = models.TextField(blank=True, null=True)
    tongtien = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    trangthai = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'donthuoc'


class Phieukham(models.Model):
    mapk = models.CharField(primary_key=True)
    mabn = models.ForeignKey(Benhnhan, models.DO_NOTHING, db_column='mabn')
    mabs = models.ForeignKey(Bacsi, models.DO_NOTHING, db_column='mabs')
    madd = models.ForeignKey(Dieuduong, models.DO_NOTHING, db_column='madd', blank=True, null=True)
    ngaykham = models.DateTimeField(blank=True, null=True)
    trieuchung = models.TextField(blank=True, null=True)
    chandoan = models.TextField(blank=True, null=True)
    huyetap = models.CharField(max_length=12, blank=True, null=True)
    nhietdo = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)
    cannang = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    chieucao = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    ghichu = models.TextField(blank=True, null=True)
    trangthai = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'phieukham'
