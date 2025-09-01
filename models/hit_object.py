from __future__ import annotations
from dataclasses import dataclass
from typing import List

# Base Hit Object

@dataclass
class HitSample:
    normal_set: int
    additional_set: int
    index: int
    volume: int
    filename: str

    @staticmethod
    def from_line(line: str) -> HitSample:
        if not line:
            line = "0:0:0:0:"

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
        values: List[str] = line.split(',')
        object_params: str = ','.join(values[5:-1])
        hit_object: HitObject = HitObject(
            x=int(values[0]),
            y=int(values[1]),
            time=int(values[2]),
            type=int(values[3]),
            hit_sound=int(values[4]),
            # Unknown number of object params skipped here
            hit_sample=HitSample.from_line(values[-1])
        )

        if hit_object.type & _CIRCLE_FLAG_BIT:
            return Circle.from_hit_object(hit_object, object_params)

        if hit_object.type & _SLIDER_FLAG_BIT:
            return Slider.from_hit_object(hit_object, object_params)

        if hit_object.type & _SPINNER_FLAG_BIT:
            return Spinner.from_hit_object(hit_object, object_params)
        
        raise Exception(f"Hit Object line type invalid: {type}")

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

@dataclass
class Slider(HitObject):
    curve_type: str
    curve_points: List[CurvePoint]
    slides: int
    length: float
    edge_sounds: List[int]
    edge_sets: List[EdgeSet]

    @staticmethod
    def from_hit_object(hit_object: HitObject, object_params: str):
        object_params_list: List[str] = object_params.split(',')
        if len(object_params_list) != 5:
            raise Exception(f"Slider object params invalid: {object_params}")

        slides: int = int(object_params_list[1])

        curve_params_list: List[str] = object_params_list[0].split("|")
        if len(curve_params_list) < 2:
            raise Exception(f"Slider curve params invalid: {object_params}")

        curve_points: List[CurvePoint] = [CurvePoint.from_line(line) for line in curve_params_list[1:]]
        edge_sounds: List[int] = [int(edge_sound) for edge_sound in object_params_list[3].split('|')]
        edge_sets: List[EdgeSet] = [EdgeSet.from_line(line) for line in object_params_list[4].split('|')] 
        if slides + 1 != len(edge_sounds) or slides + 1 != len(edge_sets):
            raise Exception(f"Slider edge lists unequal length: {object_params}")

        return Slider(
            **hit_object.__dict__,
            curve_type=curve_params_list[0],
            curve_points=curve_points,
            slides=slides,
            length=float(object_params_list[2]),
            edge_sounds=edge_sounds,
            edge_sets=edge_sets
        )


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

