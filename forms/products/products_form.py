from django import forms
from api.models.products.products import Products, ProductsBrands, ProductsCategories
from api.models.colors.colors import Colors

#####################################################################################################################

#####################################################################################################################

#Products

class ProductsCategoriesForm(forms.ModelForm):

    class Meta:
        model = ProductsCategories
        fields = ['category']
        widgets = {
            'category': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Categoria'
            }),
        }
        labels = {
            'category': 'Categoria',
        }

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')

        if not category:
            return cleaned_data

        # obtém a instância atual (edição)
        instance = getattr(self, 'instance', None)

        # busca categorias ativas com o mesmo nome
        qs = ProductsCategories.objects.filter(
            category__iexact=category,
            deleted_at__isnull=True
        )

        # se for edição, exclui a própria instância
        if instance and instance.pk:
            qs = qs.exclude(pk=instance.pk)

        # se existir alguém com mesmo nome ativo → erro
        if qs.exists():
            self.add_error('category', 'Esta categoria já está cadastrada.')

        return cleaned_data

    def save(self, commit=True):
        obj = super().save(commit=False)
        if commit:
            obj.save()
        return obj

class ProductsBrandsForm(forms.ModelForm):

    class Meta:
        model = ProductsBrands
        fields = ['brand']
        widgets = {
            'brand': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Marca'}),
        }
        labels = {
            'brand': 'Marca',
        }
        error_messages = {
            'brand': {
                'required': 'O campo "marca" é obrigatório.',
            },
        }

    def validate_unique(self):
        """
        Desativa a validação automática de unicidade do Django
        para evitar conflito antes da lógica da view.
        """
        pass

    def clean(self):
        cleaned_data = super().clean()
        brand = cleaned_data.get('brand')

        if not brand:
            return cleaned_data

        # Instância atual (edição)
        instance_id = self.instance.id if self.instance and self.instance.id else None

        # Procura conflitos apenas em marcas ATIVAS
        conflict_qs = ProductsBrands.objects.filter(
            brand__iexact=brand,
            deleted_at__isnull=True
        )

        # Se edição, não considerar a própria instância
        if instance_id:
            conflict_qs = conflict_qs.exclude(id=instance_id)

        if conflict_qs.exists():
            self.add_error('brand', 'Esta marca já está cadastrada.')

        return cleaned_data


# ---------------------
# Formulário de Produtos
# ---------------------
class ProductsForm(forms.ModelForm):

    class Meta:
        model = Products
        fields = [
            'product_name',
            'product_description',
            'category',
            'product_brand',
            'cost_price',
            'selling_price',
            'height',
            'width',
            'depth',
            'weight',
            'color',
            'note'
        ]

        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nome do produto'}),
            'product_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descrição do produto'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'product_brand': forms.Select(attrs={'class': 'form-select'}),
            'cost_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'selling_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'height': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'width': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'depth': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'color': forms.Select(attrs={'class': 'form-select'}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

        labels = {
            'product_name': 'Nome',
            'product_description': 'Descrição',
            'category': 'Categoria',
            'product_brand': 'Marca',
            'cost_price': 'Preço de custo',
            'selling_price': 'Preço de venda',
            'height': 'Altura (cm)',
            'width': 'Largura (cm)',
            'depth': 'Profundidade (cm)',
            'weight': 'Peso (kg)',
            'color': 'Cor',
            'note': 'Observações',
        }

        error_messages = {
            'product_name': {
                'required': 'O campo nome do produto é obrigatório.',
                'max_length': 'Nome muito longo.'
            },
            'product_description': {
                'max_length': 'Descrição muito longa.'
            },
            'cost_price': {
                'required': 'Informe o preço de custo.'
            },
            'selling_price': {
                'required': 'Informe o preço de venda.'
            },
        }

    # ------------------------------------------
    # Inicialização
    # ------------------------------------------
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Ordena selects
        self.fields['category'].queryset = ProductsCategories.objects.filter(deleted_at__isnull=True).order_by('category')
        self.fields['product_brand'].queryset = ProductsBrands.objects.filter(deleted_at__isnull=True).order_by('brand')
        self.fields['color'].queryset = Colors.objects.order_by('color')

    # ------------------------------------------
    # Validação personalizada
    # ------------------------------------------
    def clean(self):
        cleaned_data = super().clean()

        cost = cleaned_data.get("cost_price")
        selling = cleaned_data.get("selling_price")

        if cost and selling and selling < cost:
            self.add_error("selling_price", "O preço de venda não pode ser menor que o preço de custo.")

        return cleaned_data

    # ------------------------------------------
    # Override de save — mesma lógica dos outros forms
    # ------------------------------------------
    def save(self, commit=True):
        product = super().save(commit=False)
        if commit:
            product.save()
        return product