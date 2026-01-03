import datetime
from typing import Dict, Any
from dataclasses import dataclass
from agent.nanosuna.config import NanosunaConfig


@dataclass
class NanosunaConfiguration:
    name: str
    description: str
    configured_mcps: list
    custom_mcps: list
    restrictions: Dict[str, Any]
    version_tag: str


class NanosunaConfigManager:
    def get_current_config(self) -> NanosunaConfiguration:
        version_tag = self._generate_version_tag()
        
        return NanosunaConfiguration(
            name=NanosunaConfig.NAME,
            description=NanosunaConfig.DESCRIPTION,
            configured_mcps=NanosunaConfig.DEFAULT_MCPS.copy(),
            custom_mcps=NanosunaConfig.DEFAULT_CUSTOM_MCPS.copy(),
            restrictions=NanosunaConfig.USER_RESTRICTIONS.copy(),
            version_tag=version_tag
        )
    
    def has_config_changed(self, last_version_tag: str) -> bool:
        current = self.get_current_config()
        return current.version_tag != last_version_tag
    
    def validate_config(self, config: NanosunaConfiguration) -> tuple[bool, list[str]]:
        errors = []
        
        if not config.name.strip():
            errors.append("Name cannot be empty")
            
        return len(errors) == 0, errors
    
    def _generate_version_tag(self) -> str:
        import hashlib
        import json
        
        config_data = {
            "name": NanosunaConfig.NAME,
            "description": NanosunaConfig.DESCRIPTION,
            "system_prompt": NanosunaConfig.get_system_prompt(),
            "default_tools": NanosunaConfig.DEFAULT_TOOLS,
            "avatar": NanosunaConfig.AVATAR,
            "avatar_color": NanosunaConfig.AVATAR_COLOR,
            "restrictions": NanosunaConfig.USER_RESTRICTIONS,
        }
        
        config_str = json.dumps(config_data, sort_keys=True)
        hash_obj = hashlib.md5(config_str.encode())
        return f"config-{hash_obj.hexdigest()[:8]}" 