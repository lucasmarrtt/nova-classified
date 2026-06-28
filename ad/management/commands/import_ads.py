import json
from django.core.management.base import BaseCommand
from ad.models import Ad  # Substitua 'myapp' pelo nome do seu app

class Command(BaseCommand):
    help = 'Importa dados de anúncios de um arquivo JSON e os salva no modelo Ad'

    def add_arguments(self, parser):
        # Argumento para passar o caminho do arquivo JSON
        parser.add_argument('json_file', type=str, help='Caminho para o arquivo JSON')

    def handle(self, *args, **kwargs):
        json_file_path = kwargs['json_file']

        try:
            # Carregar o arquivo JSON
            with open(json_file_path, 'r') as file:
                data = json.load(file)

            # Iterar sobre os dados e salvar cada anúncio
            for ad_data in data:
                title = ad_data.get('title')
                price = ad_data.get('price')
                location = ad_data.get('location')
                url = ad_data.get('url')
                description = ad_data.get('description')
                image = ad_data.get('image')  # Agora a imagem vem diretamente do JSON

                # Criar o objeto Ad e salvar no banco de dados
                ad = Ad(
                    ad_title=title,
                    price=price,
                    location=location,
                    url=url,
                    content=description,
                    img_src=image if image else None  # Não tenta baixar, apenas usa o valor vindo no JSON
                )
                ad.save()

            self.stdout.write(self.style.SUCCESS(f'{len(data)} anúncios importados com sucesso!'))

        except FileNotFoundError:
            self.stdout.write(self.style.ERROR('Arquivo JSON não encontrado.'))
        except json.JSONDecodeError:
            self.stdout.write(self.style.ERROR('Erro ao decodificar o arquivo JSON.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ocorreu um erro: {str(e)}'))



# como rodar python manage.py import_ads ~/Desktop/dado.json