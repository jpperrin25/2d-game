<?xml version="1.0" encoding="UTF-8"?>
<tileset version="1.10" tiledversion="1.12.2" name="Zone01_Ladder_Core_v001" tilewidth="16" tileheight="16" tilecount="3" columns="3">
 <tile id="0" type="ladder_top">
  <properties><property name="climbable" type="bool" value="true"/><property name="collision" value="sensor_only"/><property name="ladder_segment" value="top_anchor"/></properties>
  <objectgroup draworder="index"><object id="1" x="6" y="2" width="4" height="14"/></objectgroup>
 </tile>
 <tile id="1" type="ladder_middle">
  <properties><property name="climbable" type="bool" value="true"/><property name="collision" value="sensor_only"/><property name="ladder_segment" value="repeatable_middle"/></properties>
  <objectgroup draworder="index"><object id="1" x="6" y="0" width="4" height="16"/></objectgroup>
 </tile>
 <tile id="2" type="ladder_bottom">
  <properties><property name="climbable" type="bool" value="true"/><property name="collision" value="sensor_only"/><property name="ladder_segment" value="bottom_foot"/></properties>
  <objectgroup draworder="index"><object id="1" x="6" y="0" width="4" height="14"/></objectgroup>
 </tile>
 <image source="ladder_core_v001.png" width="48" height="16"/>
</tileset>
