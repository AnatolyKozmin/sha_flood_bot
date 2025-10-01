import os
import re
import asyncio
import textwrap
import traceback
import requests
import random
from io import BytesIO
from aiogram import Bot, Router, F, types
from aiogram.filters import CommandObject
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.date import DateTrigger
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from datetime import datetime, timedelta
from aiogram.types import InputFile
from aiogram.types import ChatPermissions
from db.models import BeerStats, Mutes, Quotes, Users, Entertainments, Events, WakeUps
from aiogram.types import BufferedInputFile   
from utils.metro_coords import metro_coordinates
from geopy.distance import geodesic
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())





