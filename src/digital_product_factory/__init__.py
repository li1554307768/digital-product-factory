"""Digital Product Factory public package."""

from .factory import BriefValidationError, build_product, load_brief

__all__ = ["BriefValidationError", "build_product", "load_brief"]
__version__ = "0.1.0"
