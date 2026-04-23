"""
通用数据模型
定义 API 响应、缓存等通用数据结构
"""
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from datetime import datetime


@dataclass
class ApiResponse:
    """API 统一响应格式"""
    success: bool
    data: Any = None
    error: str = ""
    message: str = ""

    def to_dict(self) -> Dict:
        return {
            'success': self.success,
            'data': self.data,
            'error': self.error,
            'message': self.message
        }

    @classmethod
    def ok(cls, data: Any = None, message: str = "") -> 'ApiResponse':
        return cls(success=True, data=data, message=message)

    @classmethod
    def fail(cls, error: str, message: str = "") -> 'ApiResponse':
        return cls(success=False, error=error, message=message)


@dataclass
class CacheData:
    """缓存数据结构"""
    key: str
    data: Any
    timestamp: int = field(default_factory=lambda: int(datetime.now().timestamp() * 1000))
    ttl: int = 5 * 60 * 1000  # 默认 5 分钟

    def is_expired(self) -> bool:
        return (datetime.now().timestamp() * 1000 - self.timestamp) > self.ttl

    def to_dict(self) -> Dict:
        return {
            't': self.timestamp,
            'd': self.data
        }

    @classmethod
    def from_dict(cls, data: Dict) -> Optional['CacheData']:
        if not data:
            return None
        return cls(
            key="",
            data=data.get('d'),
            timestamp=data.get('t', 0)
        )
