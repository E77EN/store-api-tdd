class ProductException(Exception):
    """Exceção base para produtos"""
    pass


class ProductNotFound(ProductException):
    """Exceção para produto não encontrado"""
    def __init__(self, product_id: str):
        self.product_id = product_id
        super().__init__(f"Produto com ID {product_id} não foi encontrado")


class ProductInsertionError(ProductException):
    """Exceção para erro na inserção de produto"""
    def __init__(self, message: str = "Erro ao inserir produto no banco de dados"):
        super().__init__(message)


class ProductUpdateError(ProductException):
    """Exceção para erro na atualização de produto"""
    def __init__(self, message: str = "Erro ao atualizar produto"):
        super().__init__(message)


class ProductDeletionError(ProductException):
    """Exceção para erro na exclusão de produto"""
    def __init__(self, message: str = "Erro ao deletar produto"):
        super().__init__(message)

