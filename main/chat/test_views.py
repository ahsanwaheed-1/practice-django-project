
from rest_framework import status
from rest_framework.test import APITestCase
from django.urls import reverse

class Set_Up_Data(APITestCase):
    def setUp(self):
        # self.roomName = 'room 1'
        # self.index = reverse('index')
        # self.room = reverse('room', args=[self.roomName])
        self.product = reverse('products')
        
        self.product_data = {
            'name':'product1',
            'price':10,
            'description':'description1'
        }

        return super().setUp()

class TestViews(Set_Up_Data):

    def test_index(self):
        response = self.client.post(self.product, self.product_data, format='json')
        import pdb
        pdb.set_trace()
        self.assertEqual(response.status_code, status.HTTP_200_OK)