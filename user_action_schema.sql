DROP TABLE IF EXISTS `user_action`; 
CREATE TABLE `user_action`  ( 
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '主键ID', 
  `user_id` bigint(20) NOT NULL COMMENT '操作用户ID', 
  `target_id` bigint(20) NOT NULL COMMENT '被操作的目标ID(资源ID或帖子ID)', 
  `action_type` int(2) NOT NULL COMMENT '行为类型：1-收藏帖子，2-收藏资源，3-历史足迹', 
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '操作时间', 
  PRIMARY KEY (`id`) 
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COMMENT='用户收藏与足迹记录表';
