from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Dict, Any, Optional, Callable


@dataclass
class GenerationConfig:
    """Simple dataclass to describe decoding configuration.

    This mirrors the YAML files in ``configs/generation``.
    """

    model_name: str
    max_new_tokens: int = 2048
    temperature: float = 0.7
    top_p: float = 0.9
    top_k: int = 50
    repetition_penalty: float = 1.0
    stop_sequences: Optional[List[str]] = None
    batch_size: int = 1


class BaseModelRunner:
    """Abstract interface for model inference.

    The benchmark does not enforce a particular inference stack. Instead,
    this class documents the expected interface. You can implement concrete
    subclasses using Hugging Face Transformers, vLLM, or any other backend.

    The default implementation is a no-op placeholder and raises
    ``NotImplementedError`` on use.
    """

    def __init__(self, config: GenerationConfig):
        self.config = config

    def generate(self, prompts: Iterable[str]) -> Iterable[Dict[str, Any]]:
        """Generate answers for a sequence of prompts.

        Parameters
        ----------
        prompts:
            Iterable of raw text prompts (section instruction + decision body).

        Yields
        ------
        dict
            Each dictionary should contain at least:
            - ``'output_text'``: the model's answer as a string.
            - ``'output_len'``: length in tokens or characters.
            - ``'generation_time'``: wall-clock generation time in seconds.

        Notes
        -----
        This base class does not implement actual generation logic; it is
        meant to be subclassed.
        """
        raise NotImplementedError("BaseModelRunner.generate must be implemented in a subclass.")
