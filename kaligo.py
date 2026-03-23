// src/tourism/adapters/location-provider.adapter.ts
// 憲法 1：防禦單點故障，若 Google Maps API 斷鏈，自動切換至備援圖資
export interface MapAdapter {
  getCoordinates(address: string): Promise<{ lat: number; lng: number }>;
}

// src/tourism/services/itinerary.service.ts
import { Injectable } from '@nestjs/common';

@Injectable()
export class ItineraryService {
  /**
   * 臨界質量防禦：確保複雜的部落祭典邏輯不產生代碼嵌套崩潰
   * 針對太巴塱 Ilisin (豐年祭) 的特殊預約邏輯
   */
  async bookTribalExperience(userId: string, experienceId: string) {
    // 博弈論：資源鎖定破裂點 (防止太巴塱紅糯米體驗名額超賣)
    return await this.database.transaction(async (manager) => {
      const stock = await manager.findOne(ExperienceStock, { 
        where: { experienceId },
        lock: { mode: 'pessimistic_write' } // 強制併發控制
      });

      if (stock.remaining <= 0) {
        throw new Error('Experience Sold Out - Nash Equilibrium Reached');
      }

      // 執行扣除與訂單建立
      stock.remaining -= 1;
      await manager.save(stock);
      return { status: 'Success', code: 'GUANGFU_OP_001' };
    });
  }
}
