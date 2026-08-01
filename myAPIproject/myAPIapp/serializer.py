from rest_framework import serializers
from myAPIapp.models import *

class studentSerilizers(serializers.ModelSerializer):
    class Meta:
        model=studentModel
        fields='__all__'

class teacherSerilizers(serializers.ModelSerializer):
    class Meta:
        model=teacherModel
        fields='__all__'

class employeSerilizers(serializers.ModelSerializer):
    class Meta:
        model=employeModel
        fields='__all__'

class doctorSerilizers(serializers.ModelSerializer):
    class Meta:
        model=doctorModel
        fields='__all__'