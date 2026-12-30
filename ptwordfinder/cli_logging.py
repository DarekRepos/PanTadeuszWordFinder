"""Diagnostic logging for word searches."""

import logging


def make_logger(verbose: bool) -> logging.Logger:
    """Keep the level and stderr stream local to one CLI invocation."""
    logger = logging.Logger("ptwordfinder", logging.INFO if verbose else logging.WARNING)
    logger.addHandler(logging.StreamHandler())
    return logger
