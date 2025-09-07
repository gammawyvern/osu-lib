from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal
from typing import List

# Base Hit Object

def format_attribute(attribute: any) -> str:
    return str(attribute)

@dataclass
class HitSample:
    normal_set: int
    additional_set: int
    index: int
    volume: int
    filename: str

    @staticmethod
    def from_line(line: str) -> HitSample:
        values: List[str] = line.split(':')
        if len(values) != 5:
            raise Exception(f"Hit Sample string was incorrect: {values}")

        return HitSample(
            normal_set=int(values[0]),
            additional_set=int(values[1]),
            index=int(values[2]),
            volume=int(values[3]),
            filename=values[4]
        )

    def __str__(self):
        return f"{self.normal_set}:{self.additional_set}:{self.index}:{self.volume}:{self.filename}"

_CIRCLE_FLAG_BIT = 1 << 0
_SLIDER_FLAG_BIT = 1 << 1
_SPINNER_FLAG_BIT = 1 << 3

@dataclass
class HitObject:
    x: int
    y: int
    time: int
    type: int
    hit_sound: int
    # Object params skipped here
    hit_sample: HitSample

    @staticmethod
    def from_line(line: str) -> HitObject:
        params: List[str] = line.split(',')

        try:
            hit_sample: HitSample = HitSample.from_line(params[-1])
            object_params: str = ','.join(params[5:-1])
        except:
            hit_sample: HitSample = HitSample.from_line("0:0:0:0:")
            object_params: str = ','.join(params[5:])

        hit_object: HitObject = HitObject(
            x=int(params[0]),
            y=int(params[1]),
            time=int(params[2]),
            type=int(params[3]),
            hit_sound=int(params[4]),
            # Unknown number of object params skipped here
            hit_sample=hit_sample
        )

        if hit_object.type & _CIRCLE_FLAG_BIT:
            return Circle.from_hit_object(hit_object, object_params)

        if hit_object.type & _SLIDER_FLAG_BIT:
            return Slider.from_hit_object(hit_object, object_params)

        if hit_object.type & _SPINNER_FLAG_BIT:
            return Spinner.from_hit_object(hit_object, object_params)
        
        raise Exception(f"Hit Object line type invalid: {type}")
    
    def __str__(self):
        raise Exception("Cannot stringify base HitObject type")

# Circle Hit Object

@dataclass
class Circle(HitObject):
    @staticmethod
    def from_hit_object(hit_object: HitObject, object_params: str):
        if object_params:
            raise Exception(f"Circle object params should be empty: {object_params}")

        return Circle(
            **hit_object.__dict__
        )
    
    def __str__(self):
        attributes: List[any] = [
            self.x, self.y, self.time, self.type, self.hit_sound, self.hit_sample
        ]

        return ','.join(map(format_attribute, attributes))

# Slider Hit Object

@dataclass
class CurvePoint:
    x: int
    y: int

    @staticmethod
    def from_line(line: str) -> CurvePoint:
        values: List[str] = line.split(':')
        if len(values) != 2:
            raise Exception(f"CurvePoint line invalid: {line}")

        return CurvePoint(
            x=int(values[0]),
            y=int(values[1])
        )

    def __str__(self):
        return f"{self.x}:{self.y}"

@dataclass
class EdgeSet:
    normal_set: int
    additional_set: int

    @staticmethod
    def from_line(line: str) -> EdgeSet:
        values: List[str] = line.split(':')
        if len(values) != 2:
            raise Exception(f"EdgeSet line invalid: {line}")

        return EdgeSet(
            normal_set=int(values[0]),
            additional_set=int(values[1])
        )

    def __str__(self):
        return f"{self.normal_set}:{self.additional_set}"

@dataclass
class Slider(HitObject):
    curve_type: str
    curve_points: List[CurvePoint]
    slides: int
    length: Decimal
    edge_sounds: List[int]
    edge_sets: List[EdgeSet]

    @staticmethod
    def from_hit_object(hit_object: HitObject, object_params: str):
        object_params_list: List[str] = object_params.split(',')

        match len(object_params_list):
            case 3:
                edge_sounds: List[int] = []
                edge_sets: List[EdgeSet] = []
            case 5:
                edge_sounds: List[int] = [int(edge_sound) for edge_sound in object_params_list[3].split('|')]
                edge_sets: List[EdgeSet] = [EdgeSet.from_line(line) for line in object_params_list[4].split('|')] 
            case _:
                raise Exception(f"Slider object params invalid: {object_params}")

        curve_params_list: List[str] = object_params_list[0].split("|")
        if len(curve_params_list) < 2:
            raise Exception(f"Slider curve params invalid: {object_params}")
        if len(curve_params_list[0]) != 1:
            raise Exception(f"Slider curve type invalid: {object_params}")

        curve_points: List[CurvePoint] = [CurvePoint.from_line(line) for line in curve_params_list[1:]]

        return Slider(
            **hit_object.__dict__,
            curve_type=curve_params_list[0],
            curve_points=curve_points,
            slides=int(object_params_list[1]),
            length=Decimal(object_params_list[2]),
            edge_sounds=edge_sounds,
            edge_sets=edge_sets
        )

    def __str__(self):
        attributes: List[any] = [
            self.x, self.y, self.time, self.type, self.hit_sound,
            '|'.join(map(format_attribute, [self.curve_type] + self.curve_points)),
            self.slides,
            self.length,
            '|'.join(map(format_attribute, self.edge_sounds)),
            '|'.join(map(format_attribute, self.edge_sets)),
            self.hit_sample
        ]

        attribute_strings = [attr for attr in map(format_attribute, attributes) if attr]
        return ','.join(attribute_strings)

# Spinner Hit Object

@dataclass
class Spinner(HitObject):
    end_time: int

    @staticmethod
    def from_hit_object(hit_object: HitObject, object_params: str):
        object_params_list: List[str] = object_params.split(',')
        if len(object_params_list) != 1:
            raise Exception(f"Spinner object params are invalid: {object_params}")

        return Spinner(
            **hit_object.__dict__,
            end_time=int(object_params_list[0])
        )

    def __str__(self):
        attributes: List[any] = [
            self.x, self.y, self.time, self.type, self.hit_sound,
            self.end_time,
            self.hit_sample
        ]

        return ','.join(map(format_attribute, attributes))

