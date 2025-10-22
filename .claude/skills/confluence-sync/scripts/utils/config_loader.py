"""
Configuration loader for validation system.
Loads and validates configuration from .confluence/config.yml
"""

import os
from pathlib import Path
from typing import Dict, List, Any, Optional
import yaml
import logging

logger = logging.getLogger(__name__)


class ConfigError(Exception):
    """Configuration loading or validation error."""
    pass


class Config:
    """Configuration container for validation settings."""

    def __init__(self, config_data: Dict[str, Any]):
        self.raw = config_data
        self.validation = config_data.get('validation', {})
        self.spaces = config_data.get('spaces', {})
        self.confluence = config_data.get('confluence', {})

    @property
    def required_fields(self) -> List[str]:
        """Get list of required frontmatter fields."""
        return self.validation.get('required_fields', [
            'title',
            'status',
            'confluence'
        ])

    @property
    def valid_statuses(self) -> List[str]:
        """Get list of valid status values."""
        return self.validation.get('valid_statuses', [
            'draft',
            'in-review',
            'approved',
            'implemented',
            'deprecated'
        ])

    @property
    def check_links(self) -> bool:
        """Check if link validation is enabled."""
        return self.validation.get('check_links', True)

    @property
    def check_compatibility(self) -> bool:
        """Check if Confluence compatibility checking is enabled."""
        return self.validation.get('check_compatibility', True)

    @property
    def incompatible_features(self) -> List[str]:
        """Get list of Confluence-incompatible markdown features."""
        return self.validation.get('incompatible_features', [
            'mermaid',
            'math',
            'footnotes',
            'definition-lists'
        ])

    @property
    def space_keys(self) -> List[str]:
        """Get list of valid Confluence space keys."""
        return [space_config.get('key') for space_config in self.spaces.values()]

    def is_valid_space(self, space_key: str) -> bool:
        """Check if a space key is valid."""
        return space_key in self.space_keys


def find_config_file(start_path: Optional[Path] = None) -> Path:
    """
    Find the configuration file by walking up the directory tree.

    Args:
        start_path: Starting path for search (default: current directory)

    Returns:
        Path to config file

    Raises:
        ConfigError: If config file not found
    """
    if start_path is None:
        start_path = Path.cwd()

    current = start_path.resolve()

    # Walk up directory tree
    for parent in [current] + list(current.parents):
        config_path = parent / '.confluence' / 'config.yml'
        if config_path.exists():
            logger.debug(f"Found config at {config_path}")
            return config_path

    raise ConfigError(
        "Configuration file not found. "
        "Expected .confluence/config.yml in project root."
    )


def load_config(config_path: Optional[Path] = None) -> Config:
    """
    Load configuration from YAML file.

    Args:
        config_path: Path to config file (default: auto-detect)

    Returns:
        Config object

    Raises:
        ConfigError: If config cannot be loaded or is invalid
    """
    try:
        if config_path is None:
            config_path = find_config_file()

        logger.info(f"Loading config from {config_path}")

        with open(config_path, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)

        if not isinstance(config_data, dict):
            raise ConfigError("Config file must contain a YAML dictionary")

        config = Config(config_data)
        logger.debug(f"Config loaded: {len(config.space_keys)} spaces defined")

        return config

    except yaml.YAMLError as e:
        raise ConfigError(f"Invalid YAML in config file: {e}")
    except FileNotFoundError:
        raise ConfigError(f"Config file not found: {config_path}")
    except Exception as e:
        raise ConfigError(f"Error loading config: {e}")


def get_project_root(start_path: Optional[Path] = None) -> Path:
    """
    Get project root directory (where .confluence directory is).

    Args:
        start_path: Starting path for search (default: current directory)

    Returns:
        Path to project root

    Raises:
        ConfigError: If project root cannot be found
    """
    try:
        config_path = find_config_file(start_path)
        return config_path.parent.parent  # .confluence/config.yml -> project root
    except ConfigError:
        raise ConfigError("Cannot determine project root")
