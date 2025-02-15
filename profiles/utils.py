import uuid

# Gerar ID aleatório
import random


def get_random_code():
    code = str(uuid.uuid4())[:8].replace('-', '').lower()
    return code


# ID aleatório
def create_new_ref_number():
      return str(random.randint(1000000000, 9999999999))