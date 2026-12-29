from orjson.const import OPT_SERIALIZE_NUMPY

import json
from typing import Any, Optional

import numpy


def convert_numpy(data: Any) -> Any:
	if isinstance(data, numpy.ndarray):
		return data.tolist()
	elif isinstance(data, numpy.generic):
		return data.item()

	return data


def dumps(data: Any, option: Optional[int] = 0) -> str:
	if option and option & OPT_SERIALIZE_NUMPY:
		default = convert_numpy
	else:
		default = None

	return json.dumps(data, default=default)
